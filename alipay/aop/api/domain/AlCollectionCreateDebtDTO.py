#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CollectionFileDTO import CollectionFileDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlCollectionCreateDebtDTO(AlipayModel):
    files: Optional[List[CollectionFileDTO]] = None
    overdue_end_date: Optional[str] = None
    overdue_start_date: Optional[str] = None
    overdue_statement: Optional[str] = None
    total_amount: Optional[str] = None
