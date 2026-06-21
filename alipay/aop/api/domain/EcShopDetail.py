#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcActivityInfo import EcActivityInfo
from alipay.aop.api.domain.EcMccInfo import EcMccInfo
from alipay.aop.api.domain.EcTradeIdentityInfo import EcTradeIdentityInfo
from alipay.aop.api.domain.EcTradingAreaInfo import EcTradingAreaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcShopDetail(AlipayModel):
    accuracy_level: Optional[str] = None
    activity_info_list: Optional[List[EcActivityInfo]] = None
    city_id: Optional[str] = None
    city_name: Optional[str] = None
    district_id: Optional[str] = None
    district_name: Optional[str] = None
    has_legal_cert_no: Optional[str] = None
    has_out_door_pic: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mcc_list: Optional[List[EcMccInfo]] = None
    poi_id: Optional[str] = None
    province_id: Optional[str] = None
    province_name: Optional[str] = None
    shop_address: Optional[str] = None
    shop_alias: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_type: Optional[str] = None
    support_invoice: Optional[str] = None
    trade_identity_info_list: Optional[List[EcTradeIdentityInfo]] = None
    trading_area_info: Optional[EcTradingAreaInfo] = None
