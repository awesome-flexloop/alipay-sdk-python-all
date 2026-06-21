#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEbikerentalStoreSyncModel(AlipayModel):
    business_time: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    other_return_store_ids: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    service_provider: Optional[str] = None
    status: Optional[str] = None
    store_address: Optional[str] = None
    store_contact: Optional[str] = None
    store_ebike_config_tags: Optional[str] = None
    store_id: Optional[str] = None
    store_image_url: Optional[str] = None
    store_location_coordinates: Optional[str] = None
    store_name: Optional[str] = None
    store_service_tags: Optional[str] = None
    support_multiple_stores_return_flag: Optional[str] = None
    sync_type: Optional[str] = None
