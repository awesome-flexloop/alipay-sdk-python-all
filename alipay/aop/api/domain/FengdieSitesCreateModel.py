#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieActivityCreatePageData import FengdieActivityCreatePageData
from alipay.aop.api.domain.FengdieActivityCreatePagesData import FengdieActivityCreatePagesData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieSitesCreateModel(AlipayModel):
    domain: Optional[str] = None
    name: Optional[str] = None
    offline_time: Optional[str] = None
    page: Optional[FengdieActivityCreatePageData] = None
    pages: Optional[List[FengdieActivityCreatePagesData]] = None
    title: Optional[str] = None
