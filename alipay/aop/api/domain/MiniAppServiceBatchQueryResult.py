#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppServiceBatchQueryResult(AlipayModel):
    aggre_sales: Optional[str] = None
    available: Optional[str] = None
    detail_url: Optional[str] = None
    expert_remark: Optional[str] = None
    expert_remark_icon: Optional[str] = None
    featured_labels: Optional[str] = None
    item_id: Optional[str] = None
    marketing_labels: Optional[str] = None
    point: Optional[str] = None
    point_preferential_yuan: Optional[str] = None
    rank_link: Optional[str] = None
    rank_pos: Optional[str] = None
    reason_desc: Optional[str] = None
    service_id: Optional[str] = None
    sub_cat_name: Optional[str] = None
    yuan: Optional[str] = None
