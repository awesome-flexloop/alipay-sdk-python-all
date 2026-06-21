#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ListCallDetailRecordsRequest import ListCallDetailRecordsRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalListcalldetailsBatchqueryModel(AlipayModel):
    list_call_detail_records_request: Optional[ListCallDetailRecordsRequest] = None
