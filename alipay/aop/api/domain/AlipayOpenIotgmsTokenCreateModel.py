#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QueryParam import QueryParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotgmsTokenCreateModel(AlipayModel):
    functions: Optional[str] = None
    open_id: Optional[str] = None
    query_list: Optional[List[QueryParam]] = None
    scene: Optional[str] = None
    user_id: Optional[str] = None
