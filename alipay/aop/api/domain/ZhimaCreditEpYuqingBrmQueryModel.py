#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpYuqingBrmQueryModel(AlipayModel):
    begin: Optional[str] = None
    crn: Optional[str] = None
    doc_self_content_sign: Optional[str] = None
    end: Optional[str] = None
    entities_and: Optional[str] = None
    entities_or: Optional[str] = None
    ids: Optional[str] = None
    keywords_and: Optional[str] = None
    keywords_or: Optional[str] = None
    labels: Optional[str] = None
    need_entity_agg: Optional[str] = None
    need_label_agg: Optional[str] = None
    page: Optional[str] = None
    size: Optional[str] = None
    use_update_time: Optional[str] = None
