#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ItemConsultRequest import ItemConsultRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceVoucherResultConsultModel(AlipayModel):
    isv_pid: Optional[str] = None
    item_consult_list: Optional[ItemConsultRequest] = None
    merchant_pid: Optional[str] = None
    order_amount: Optional[str] = None
    scene_code: Optional[str] = None
