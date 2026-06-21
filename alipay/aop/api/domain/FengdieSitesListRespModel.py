#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieListPaginator import FengdieListPaginator
from alipay.aop.api.domain.FengdieSitesListModel import FengdieSitesListModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieSitesListRespModel(AlipayModel):
    list: Optional[List[FengdieSitesListModel]] = None
    paginator: Optional[FengdieListPaginator] = None
