#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FengdieSitesCreateModel import FengdieSitesCreateModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolFengdieSitesCreateModel(AlipayModel):
    activity: Optional[FengdieSitesCreateModel] = None
    operator: Optional[str] = None
    space_id: Optional[str] = None
    template_name: Optional[str] = None
