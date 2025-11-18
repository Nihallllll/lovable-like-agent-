from pydantic import BaseModel, Field
class Schema(BaseModel):
    name: str = Field(description="name of the app to build")
    stack: str = Field(description="the tech stack that will be used example:react, js, python etc")
    features: str = Field(description="List of features that programm or website will have")
    structure: str = Field(description="finally the code structure of that project, like the list of files it will have")

