#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiFqAwardReceiveModel(AlipayModel):
    acquire_mode: Optional[str] = None
    discount: Optional[str] = None
    goods_name: Optional[str] = None
    goods_num: Optional[str] = None
    goods_type: Optional[str] = None
    industry: Optional[str] = None
    open_id: Optional[str] = None
    pid: Optional[str] = None
    product_code: Optional[str] = None
    scene_type: Optional[str] = None
    smid: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    total_amount: Optional[str] = None
    trade_place: Optional[str] = None
    trading: Optional[str] = None
    user_id: Optional[str] = None
