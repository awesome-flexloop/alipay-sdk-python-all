#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpgradeInfo(AlipayModel):
    upgrade_after: Optional[str] = None
    upgrade_before: Optional[str] = None
    upgrade_force: Optional[str] = None
    upgrade_target: Optional[str] = None
