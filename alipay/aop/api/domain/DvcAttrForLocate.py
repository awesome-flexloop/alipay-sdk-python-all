#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DvcAttrForLocate(AlipayModel):
    bluetooth_mac: Optional[str] = None
    mall_group_cid: Optional[str] = None
    mall_group_name: Optional[str] = None
    poi_address: Optional[str] = None
    poi_city_name: Optional[str] = None
    poi_district_name: Optional[str] = None
    poi_id: Optional[str] = None
    poi_latitude: Optional[str] = None
    poi_longitude: Optional[str] = None
    poi_name: Optional[str] = None
    poi_province_name: Optional[str] = None
    scanned_ble_info: Optional[str] = None
    scanned_cdma_info: Optional[str] = None
    scanned_gsm_info: Optional[str] = None
    scanned_lte_info: Optional[str] = None
    scanned_wcdma_info: Optional[str] = None
    scanned_wifi_info: Optional[str] = None
