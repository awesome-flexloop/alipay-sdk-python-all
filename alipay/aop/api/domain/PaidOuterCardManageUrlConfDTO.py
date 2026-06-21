#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaidOuterCardManageUrlConfDTO(AlipayModel):
    cycle_manage_url: Optional[str] = None
    downgrade_url: Optional[str] = None
    refund_url: Optional[str] = None
    renew_url: Optional[str] = None
    upgrade_url: Optional[str] = None
