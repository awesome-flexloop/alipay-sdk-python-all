#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ColumnMoreInfoModel import ColumnMoreInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ViewColumnInfoModel(AlipayModel):
    code: Optional[str] = None
    column_more_info: Optional[ColumnMoreInfoModel] = None
    operate_type: Optional[str] = None
    title: Optional[str] = None
    value: Optional[str] = None
