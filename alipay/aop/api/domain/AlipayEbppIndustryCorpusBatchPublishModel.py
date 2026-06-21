#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCorpusBatchPublishModel(AlipayModel):
    bot_id: Optional[str] = None
    corpus_type: Optional[str] = None
    out_corpus_id_list: Optional[str] = None
    publish_name: Optional[str] = None
    publish_type: Optional[str] = None
