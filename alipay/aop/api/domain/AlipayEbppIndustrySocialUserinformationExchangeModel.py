#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySocialUserinformationExchangeModel(AlipayModel):
    ins_card_id_encrypt: Optional[str] = None
    sm_4_iv: Optional[str] = None
