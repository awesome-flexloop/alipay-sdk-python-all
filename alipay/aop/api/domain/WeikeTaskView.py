#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WeikeTaskView(AlipayModel):
    desc: Optional[str] = None
    id: Optional[str] = None
    img: Optional[str] = None
    name: Optional[str] = None
    salary: Optional[str] = None
    task_count: Optional[str] = None
    url: Optional[str] = None
