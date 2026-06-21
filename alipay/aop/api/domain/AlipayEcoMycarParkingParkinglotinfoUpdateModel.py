#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessItem import BusinessItem
from alipay.aop.api.domain.ParkingLotChargingRuleInfo import ParkingLotChargingRuleInfo
from alipay.aop.api.domain.ParkingLotServiceInfo import ParkingLotServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingParkinglotinfoUpdateModel(AlipayModel):
    agent_id: Optional[str] = None
    business_isv: Optional[List[BusinessItem]] = None
    charge_sum_space: Optional[str] = None
    charging_rule: Optional[List[ParkingLotChargingRuleInfo]] = None
    city_id: Optional[str] = None
    contact_alipay: Optional[str] = None
    contact_email: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_name: Optional[str] = None
    contact_tel: Optional[str] = None
    contact_weixin: Optional[str] = None
    equipment_name: Optional[str] = None
    is_support_invoice: Optional[str] = None
    isv_mobile: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mchnt_id: Optional[str] = None
    original_isv_appid: Optional[str] = None
    original_isv_mobile: Optional[str] = None
    original_isv_name: Optional[str] = None
    original_isv_pid: Optional[str] = None
    out_parking_id: Optional[str] = None
    parking_address: Optional[str] = None
    parking_end_time: Optional[str] = None
    parking_fee_description: Optional[str] = None
    parking_fee_description_img: Optional[str] = None
    parking_id: Optional[str] = None
    parking_lot_type: Optional[str] = None
    parking_mobile: Optional[str] = None
    parking_name: Optional[str] = None
    parking_number: Optional[str] = None
    parking_poiid: Optional[str] = None
    parking_start_time: Optional[str] = None
    parking_type: Optional[str] = None
    pay_type: Optional[str] = None
    payment_mode: Optional[str] = None
    remain_space: Optional[str] = None
    serivce_url: Optional[str] = None
    service_list: Optional[List[ParkingLotServiceInfo]] = None
    shopingmall_id: Optional[str] = None
    sum_space: Optional[str] = None
    support_after_pay: Optional[str] = None
    time_out: Optional[str] = None
