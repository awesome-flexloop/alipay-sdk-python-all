#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandLeadsCreateModel(AlipayModel):
    address: Optional[str] = None
    brand_id: Optional[str] = None
    business_license_key: Optional[str] = None
    city_code: Optional[str] = None
    contact_phone: Optional[str] = None
    customer_id: Optional[str] = None
    device_num: Optional[str] = None
    device_type: Optional[str] = None
    district_code: Optional[str] = None
    isv_pid: Optional[str] = None
    latitude: Optional[str] = None
    leads_from_l_1: Optional[str] = None
    leads_from_l_2: Optional[str] = None
    leads_name: Optional[str] = None
    longitude: Optional[str] = None
    mcc_l_1: Optional[str] = None
    mcc_l_2: Optional[str] = None
    out_biz_id: Optional[str] = None
    out_door_pic_oss_key: Optional[str] = None
    province_code: Optional[str] = None
    scene_code: Optional[str] = None
    store_id: Optional[str] = None
    submit_object: Optional[str] = None
    work_channel: Optional[str] = None
