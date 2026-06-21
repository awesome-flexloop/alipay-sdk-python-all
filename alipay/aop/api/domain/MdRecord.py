#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FvPairList import FvPairList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MdRecord(AlipayModel):
    data_struct: Optional[str] = None
    dicode: Optional[str] = None
    diname: Optional[str] = None
    dynamic_fields: Optional[List[FvPairList]] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    memo: Optional[str] = None
    multi_parents: Optional[str] = None
