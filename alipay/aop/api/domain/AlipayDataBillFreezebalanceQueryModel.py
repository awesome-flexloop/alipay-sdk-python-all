#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillFreezebalanceQueryModel(AlipayModel):
    bill_user_id: Optional[str] = None
    freeze_type: Optional[str] = None
