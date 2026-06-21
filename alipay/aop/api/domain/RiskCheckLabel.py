#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CheckSubLabel import CheckSubLabel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskCheckLabel(AlipayModel):
    check_sub_labels: Optional[List[CheckSubLabel]] = None
    label: Optional[str] = None
    rate: Optional[str] = None
