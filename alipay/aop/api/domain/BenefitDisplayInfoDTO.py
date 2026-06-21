#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitDisplayInfoDTO(AlipayModel):
    action_text: Optional[str] = None
    action_type: Optional[str] = None
    action_url: Optional[str] = None
    benefit_detail_images: Optional[str] = None
    benefit_image: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
