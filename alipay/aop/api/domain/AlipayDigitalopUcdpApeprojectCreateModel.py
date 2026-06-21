#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApeRecommendStrategy import ApeRecommendStrategy
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApeprojectCreateModel(AlipayModel):
    actual_merchant_id: Optional[str] = None
    invoker_id: Optional[str] = None
    merchant_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    org_id: Optional[str] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None
    recommend_strategy: Optional[ApeRecommendStrategy] = None
    template_code: Optional[str] = None
