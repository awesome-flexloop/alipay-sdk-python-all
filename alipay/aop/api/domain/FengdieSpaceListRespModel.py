#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieListPaginator import FengdieListPaginator
from alipay.aop.api.domain.FengdieSpaceDetailModel import FengdieSpaceDetailModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieSpaceListRespModel(AlipayModel):
    list: Optional[List[FengdieSpaceDetailModel]] = None
    paginator: Optional[FengdieListPaginator] = None
