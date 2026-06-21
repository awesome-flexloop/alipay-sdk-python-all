#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieListPaginator import FengdieListPaginator
from alipay.aop.api.domain.FengdieTemplateDetailModel import FengdieTemplateDetailModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieTemplateListRespModel(AlipayModel):
    list: Optional[List[FengdieTemplateDetailModel]] = None
    paginator: Optional[FengdieListPaginator] = None
