#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEbikeChargestationSyncModel(AlipayModel):
    address: Optional[str] = None
    available_plug_count: Optional[str] = None
    brand_code: Optional[str] = None
    brand_name: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    data_source: Optional[str] = None
    detail_link_url: Optional[str] = None
    device_field_type: Optional[str] = None
    device_lbs: Optional[str] = None
    device_name: Optional[str] = None
    device_no: Optional[str] = None
    device_status: Optional[str] = None
    device_type_code: Optional[str] = None
    fee_desc: Optional[str] = None
    field_image_list: Optional[str] = None
    field_service_desc: Optional[str] = None
    maximum_power: Optional[str] = None
    pay_type: Optional[str] = None
    plug_sum: Optional[str] = None
    province: Optional[str] = None
    station_name: Optional[str] = None
    station_no: Optional[str] = None
    sync_type: Optional[str] = None
