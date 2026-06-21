#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieActivityComponentModel import FengdieActivityComponentModel
from alipay.aop.api.domain.FengdieActivitySchemaModel import FengdieActivitySchemaModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieActivityCreatePagesData(AlipayModel):
    components: Optional[List[FengdieActivityComponentModel]] = None
    page_data: Optional[List[FengdieActivitySchemaModel]] = None
    page_path: Optional[str] = None
    title: Optional[str] = None
