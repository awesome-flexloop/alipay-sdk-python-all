#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationRecyclecampBenefitSyncModel(AlipayModel):
    outer_benefit_id: Optional[str] = None
    remain_inventory: Optional[str] = None
    sync_timestamp: Optional[str] = None
    sync_type: Optional[str] = None
