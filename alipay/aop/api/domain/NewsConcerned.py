#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NewsConcernedLabel import NewsConcernedLabel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsConcerned(AlipayModel):
    has_id: Optional[str] = None
    id: Optional[str] = None
    label: Optional[List[NewsConcernedLabel]] = None
    name: Optional[str] = None
