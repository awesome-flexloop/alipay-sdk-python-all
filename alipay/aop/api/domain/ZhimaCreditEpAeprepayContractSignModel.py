#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAeprepayContractSignModel(AlipayModel):
    alipay_uid: Optional[str] = None
    havana_id: Optional[str] = None
    open_id: Optional[str] = None
    seller_login_id: Optional[str] = None
