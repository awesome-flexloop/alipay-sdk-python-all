#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmSwArticleBatchqueryModel(AlipayModel):
    category_id: Optional[str] = None
    ccs_instance_id: Optional[str] = None
    end_time: Optional[str] = None
    ids: Optional[str] = None
    keyword: Optional[str] = None
    keywords: Optional[str] = None
    library_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    search_all_category: Optional[str] = None
    search_category_type: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
