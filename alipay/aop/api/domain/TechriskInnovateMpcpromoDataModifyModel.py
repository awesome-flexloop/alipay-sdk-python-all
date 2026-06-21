#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ColumnData import ColumnData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskInnovateMpcpromoDataModifyModel(AlipayModel):
    add_data_list: Optional[List[ColumnData]] = None
    del_data_list: Optional[List[ColumnData]] = None
    filename: Optional[str] = None
    row_info_list: Optional[str] = None
