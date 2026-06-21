#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LoadInfoNode import LoadInfoNode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeclareStrategy(AlipayModel):
    declare_adjustment: Optional[List[LoadInfoNode]] = None
    declare_load: Optional[List[LoadInfoNode]] = None
