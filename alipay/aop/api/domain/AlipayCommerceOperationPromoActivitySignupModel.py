#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationPromoActivitySignupModel(AlipayModel):
    activity_code: Optional[str] = None
    scene_code: Optional[str] = None
    sign_up_info: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
