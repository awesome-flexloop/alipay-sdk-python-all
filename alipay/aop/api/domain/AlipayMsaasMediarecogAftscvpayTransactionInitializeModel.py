#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodInfo import GoodInfo
from alipay.aop.api.domain.WeightFloor import WeightFloor
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAftscvpayTransactionInitializeModel(AlipayModel):
    air_identify: Optional[str] = None
    device_identify_type: Optional[str] = None
    goods_infos: Optional[List[GoodInfo]] = None
    machine_type: Optional[str] = None
    open_id: Optional[str] = None
    record_video: Optional[str] = None
    right_goods_infos: Optional[List[GoodInfo]] = None
    scene: Optional[str] = None
    single_pad_door_pos: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    sub_merchant_name: Optional[str] = None
    terminal_id: Optional[str] = None
    total_floors: Optional[str] = None
    transaction_id: Optional[str] = None
    type: Optional[str] = None
    uid: Optional[str] = None
    weight_template: Optional[List[WeightFloor]] = None
