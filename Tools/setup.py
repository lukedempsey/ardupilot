from setuptools import setup, find_packages
import os


version = '0.0.0'
if "VERSION" in os.environ:
    version = os.getenv('VERSION')


setup(name='ardupilot-sim',
      version=version,
      description='Ardupilot simulator',
      url='git@git.tools.swoop.aero:embedded/aircraft/ardupilot.git',
      author='Luke Dempsey, Andrew Thomas',
      author_email='luke@swoop.aero',
      license='MIT',
      packages=find_packages(include=("autotest/*")),
      install_requires=["pymavlink"], # TODO: link to our own pymavlink tag
      include_package_data=True,  # include files specified in MANIFEST.in
      zip_safe=False)

