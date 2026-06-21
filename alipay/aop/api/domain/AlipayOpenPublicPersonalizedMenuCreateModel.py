#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ButtonObject import ButtonObject
from alipay.aop.api.domain.LabelRule import LabelRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicPersonalizedMenuCreateModel(AlipayModel):
    button: Optional[List[ButtonObject]] = None
    group_id: Optional[str] = None
    label_rule: Optional[List[LabelRule]] = None
    mobile_client_type: Optional[str] = None
    type: Optional[str] = None
