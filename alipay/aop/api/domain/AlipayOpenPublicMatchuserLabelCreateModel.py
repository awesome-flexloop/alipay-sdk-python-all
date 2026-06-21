#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Matcher import Matcher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicMatchuserLabelCreateModel(AlipayModel):
    label_id: Optional[str] = None
    label_value: Optional[str] = None
    matchers: Optional[List[Matcher]] = None
