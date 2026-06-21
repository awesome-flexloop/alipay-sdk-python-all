#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubCheckLabel import SubCheckLabel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DetectCheckLabel(AlipayModel):
    label: Optional[str] = None
    rate: Optional[str] = None
    sub_check_labels: Optional[List[SubCheckLabel]] = None
