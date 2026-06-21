#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Kv import Kv
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockMessageSendModel(AlipayModel):
    agreement_no: Optional[str] = None
    category: Optional[str] = None
    msg_id: Optional[str] = None
    param: Optional[List[Kv]] = None
    sub_category: Optional[str] = None
    template: Optional[str] = None
