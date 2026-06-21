#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardQuickServiceDTO import CardQuickServiceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardLevelConfigDTO(AlipayModel):
    background_url: Optional[str] = None
    banner_image_url: Optional[str] = None
    banner_url: Optional[str] = None
    level: Optional[str] = None
    logo_url: Optional[str] = None
    quick_services: Optional[List[CardQuickServiceDTO]] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
