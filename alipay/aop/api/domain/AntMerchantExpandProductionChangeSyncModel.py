#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandProductionChangeSyncModel(AlipayModel):
    batch_no: Optional[str] = None
    complete_date: Optional[str] = None
    production_phase: Optional[str] = None
    project_no: Optional[str] = None
    success_amount: Optional[str] = None
