#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Option import Option
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeLabel(AlipayModel):
    biz: Optional[str] = None
    category: Optional[str] = None
    data_type: Optional[str] = None
    label_code: Optional[str] = None
    label_id: Optional[str] = None
    label_name: Optional[str] = None
    operator: Optional[str] = None
    options: Optional[List[Option]] = None
    type: Optional[str] = None
