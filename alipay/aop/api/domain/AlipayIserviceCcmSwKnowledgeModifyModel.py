#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SpuDetail import SpuDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmSwKnowledgeModifyModel(AlipayModel):
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    content: Optional[str] = None
    ext_id: Optional[str] = None
    extend_titles: Optional[str] = None
    icon: Optional[str] = None
    id: Optional[str] = None
    is_delete: Optional[str] = None
    is_searchable: Optional[str] = None
    library_id: Optional[str] = None
    library_name: Optional[str] = None
    spu: Optional[SpuDetail] = None
    tags: Optional[str] = None
    title: Optional[str] = None
