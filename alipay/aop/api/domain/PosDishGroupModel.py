#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PosDishGroupDetailModel import PosDishGroupDetailModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosDishGroupModel(AlipayModel):
    create_user: Optional[str] = None
    detail_list: Optional[List[PosDishGroupDetailModel]] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    query_detail_list: Optional[List[PosDishGroupDetailModel]] = None
    shop_id: Optional[str] = None
    sort: Optional[str] = None
    status: Optional[str] = None
    sync_type: Optional[str] = None
    unit_count_limit: Optional[str] = None
    update_user: Optional[str] = None
