#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCorpusDetailQueryModel(AlipayModel):
    bot_id: Optional[str] = None
    corpus_type: Optional[str] = None
    out_corpus_id: Optional[str] = None
