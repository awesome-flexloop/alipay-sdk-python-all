#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ColumnDefinition import ColumnDefinition
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TableSchema(AlipayModel):
    columns: Optional[List[ColumnDefinition]] = None
    description: Optional[str] = None
    name: Optional[str] = None
