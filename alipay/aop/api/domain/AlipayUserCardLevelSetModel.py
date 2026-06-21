#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardLevelConfigDTO import CardLevelConfigDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCardLevelSetModel(AlipayModel):
    card_level_config: Optional[CardLevelConfigDTO] = None
    operate_type: Optional[str] = None
    template_id: Optional[str] = None
