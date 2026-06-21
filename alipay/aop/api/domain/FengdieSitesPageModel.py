#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieActivitySchemaModel import FengdieActivitySchemaModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieSitesPageModel(AlipayModel):
    alias: Optional[str] = None
    is_home_page: Optional[str] = None
    origin_url: Optional[str] = None
    schema: Optional[List[FengdieActivitySchemaModel]] = None
    snapshot: Optional[str] = None
    url: Optional[str] = None
