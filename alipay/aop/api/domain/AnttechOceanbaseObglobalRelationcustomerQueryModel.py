#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QueryCustomerAndLeadsByUidRequest import QueryCustomerAndLeadsByUidRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalRelationcustomerQueryModel(AlipayModel):
    query_customer_and_leads_by_uid_request: Optional[List[QueryCustomerAndLeadsByUidRequest]] = None
