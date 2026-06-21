#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpAdminPenaltyPunishDetailsInfo import EpAdminPenaltyPunishDetailsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpAdminPenaltyPartiesInfo(AlipayModel):
    name: Optional[str] = None
    punish_details: Optional[List[EpAdminPenaltyPunishDetailsInfo]] = None
