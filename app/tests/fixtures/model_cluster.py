import pytest
import random

from datetime import datetime

from centurion_erp.itim.models.clusters import Cluster
from centurion_erp.itim.serializers.cluster import (
    ClusterBaseSerializer,
    ClusterModelSerializer,
    ClusterViewSerializer
)



@pytest.fixture( scope = 'class')
def model_cluster(clean_model_from_db):

    yield Cluster

    clean_model_from_db(Cluster)


@pytest.fixture( scope = 'class')
def kwargs_cluster(kwargs_centurionmodel, django_db_blocker,
    model_itasset, kwargs_itasset,
    model_clustertype, kwargs_clustertype
):

    def factory():

        with django_db_blocker.unblock():

            kwargs = kwargs_itasset()
            kwargs['serial_number'] = f'clu-{random.randint(100, 999)}-{random.randint(100, 999)}-654'
            kwargs['uuid'] = f'1cf{random.randint(100, 999)}d4-1776-4{random.randint(100, 999)}-8{random.randint(100, 999)}-0{random.randint(100, 999)}4a43d60e'

            node = model_itasset.objects.create( **kwargs )
            cluster_type = model_clustertype.objects.create( **kwargs_clustertype() )

        kwargs = {
            **kwargs_centurionmodel(),
            'name': 'cluster_' + str( datetime.now().strftime("%H%M%S") + f"{datetime.now().microsecond // 100:04d}" ),
            'nodes': [ node ],
            'cluster_type': cluster_type,
            'config': { 'config_key_1': 'config_value_1' }
        }

        return kwargs

    yield factory




@pytest.fixture( scope = 'class')
def serializer_cluster():

    yield {
        'base': ClusterBaseSerializer,
        'model': ClusterModelSerializer,
        'view': ClusterViewSerializer
    }
