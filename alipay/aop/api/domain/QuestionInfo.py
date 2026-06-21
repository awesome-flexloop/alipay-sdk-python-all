#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuestionInfo(AlipayModel):
    group_name: Optional[str] = None
    hits: Optional[str] = None
    id: Optional[str] = None
    library_id: Optional[str] = None
    title: Optional[str] = None
