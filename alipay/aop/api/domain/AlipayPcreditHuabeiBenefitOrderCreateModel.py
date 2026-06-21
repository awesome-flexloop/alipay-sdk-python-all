#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KeyValuePair import KeyValuePair
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiBenefitOrderCreateModel(AlipayModel):
    alipay_biz_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_param: Optional[List[KeyValuePair]] = None
    biz_time: Optional[str] = None
    need_repeat: Optional[str] = None
    out_goods_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_sku_id: Optional[str] = None
    scene: Optional[str] = None
    trigger_send: Optional[str] = None
