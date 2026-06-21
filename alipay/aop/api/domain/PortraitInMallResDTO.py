#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PopulationDTO import PopulationDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PortraitInMallResDTO(AlipayModel):
    live_user: Optional[PopulationDTO] = None
    settled_user: Optional[PopulationDTO] = None
    work_user: Optional[PopulationDTO] = None
