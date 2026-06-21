#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppxCategoryVO(AlipayModel):
    cat_id: Optional[str] = None
    cat_level: Optional[str] = None
    cat_name: Optional[str] = None
    cat_status: Optional[str] = None
    f_cat_id: Optional[str] = None
    item_types: Optional[str] = None
    qualification_status: Optional[str] = None
