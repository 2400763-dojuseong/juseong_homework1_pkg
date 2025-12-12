from setuptools import find_packages, setup

package_name = 'juseong_homework1_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='juseong',
    maintainer_email='2400763@kunsan.ac.kr',
    description='Homework 1 package for Juseong',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'publisher = juseong_homework1_pkg.juseong_publisher:main',
            'subscriber = juseong_homework1_pkg.juseong_subscriber:main',
        ],
    },
)
