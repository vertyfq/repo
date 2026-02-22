import graphene
from django.contrib.auth import get_user_model
from graphene_django import DjangoObjectType
from graphql_jwt.decorators import login_required
from graphene_file_upload.scalars import Upload
from graphql_jwt.shortcuts import get_token

from files.models import UserFile

User = get_user_model()


class UserType(DjangoObjectType):
    class Meta:
        model = User
        fields = ("id", "email", "username")


class FileType(DjangoObjectType):
    class Meta:
        model = UserFile
        fields = ("id", "file", "line_count", "created_at")

    info = graphene.String()

    def resolve_info(self, info):
        return f"line_count: {self.line_count}" if self.line_count is not None else "processing"


class Register(graphene.Mutation):
    user = graphene.Field(UserType)

    class Arguments:
        email = graphene.String(required=True)
        password = graphene.String(required=True)
        username = graphene.String()

    def mutate(self, info, email, password, username=None):
        if username is None:
            username = email.split("@")[0]
        if User.objects.filter(username=username).exists():
            raise ValueError("Username already exists")
        if User.objects.filter(email=email).exists():
            raise ValueError("Email already exists")
        user = User.objects.create_user(username=username, email=email, password=password)
        return Register(user=user)


class Login(graphene.Mutation):
    token = graphene.String()
    user = graphene.Field(UserType)

    class Arguments:
        email = graphene.String(required=True)
        password = graphene.String(required=True)

    def mutate(self, info, email, password):
        user = User.objects.filter(email=email).first()
        if not user or not user.check_password(password):
            raise ValueError("Invalid credentials")
        token = get_token(user)
        return Login(token=token, user=user)


class Logout(graphene.Mutation):
    ok = graphene.Boolean()

    def mutate(self, info):
        return Logout(ok=True)


class UploadFile(graphene.Mutation):
    file = graphene.Field(FileType)

    class Arguments:
        file = Upload(required=True)

    @login_required
    def mutate(self, info, file):
        from django.core.files.base import ContentFile
        user = info.context.user
        uf = UserFile.objects.create(user=user, line_count=None)
        content = file.read()
        name = getattr(file, "name", "upload")
        uf.file.save(name, ContentFile(content), save=True)
        uf.save()
        try:
            count = content.count(b"\n") + (1 if content and not content.endswith(b"\n") else 0)
            if content and not count:
                count = 1
        except Exception:
            count = 0
        uf.line_count = count
        uf.save(update_fields=["line_count"])
        return UploadFile(file=uf)


class Query(graphene.ObjectType):
    me = graphene.Field(UserType)
    file_info = graphene.Field(FileType, file_id=graphene.Int(required=True))
    hello = graphene.String()

    def resolve_hello(self, info):
        return "GraphQL работает!"

    @login_required
    def resolve_me(self, info):
        return info.context.user

    @login_required
    def resolve_file_info(self, info, file_id):
        return UserFile.objects.filter(user=info.context.user, id=file_id).first()


class Mutation(graphene.ObjectType):
    register = Register.Field()
    login = Login.Field()
    logout = Logout.Field()
    upload_file = UploadFile.Field()


schema = graphene.Schema(query=Query, mutation=Mutation)
