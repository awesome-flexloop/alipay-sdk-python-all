#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CorpusPublishTaskQueryParam import CorpusPublishTaskQueryParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCorpusCommonQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    corpus_publish_task_query_param: Optional[CorpusPublishTaskQueryParam] = None
    corpus_sync_batch_id: Optional[str] = None
