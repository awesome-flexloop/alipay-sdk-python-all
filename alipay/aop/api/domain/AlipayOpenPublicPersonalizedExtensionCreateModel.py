#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtensionArea import ExtensionArea
from alipay.aop.api.domain.LabelRule import LabelRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicPersonalizedExtensionCreateModel(AlipayModel):
    areas: Optional[List[ExtensionArea]] = None
    label_rule: Optional[List[LabelRule]] = None
