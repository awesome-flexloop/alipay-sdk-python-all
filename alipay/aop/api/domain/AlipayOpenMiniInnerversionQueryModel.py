#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionQueryModel(AlipayModel):
    bundle_id: Optional[str] = None
    bundle_ids: Optional[str] = None
    first_sort_col: Optional[str] = None
    first_sort_col_order: Optional[str] = None
    group_status_list: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_app_id_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    version_list: Optional[str] = None
