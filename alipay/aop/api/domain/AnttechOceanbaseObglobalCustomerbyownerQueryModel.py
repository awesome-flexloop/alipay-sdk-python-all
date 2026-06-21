#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.QueryCustomerByBdWorkNoRequest import QueryCustomerByBdWorkNoRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalCustomerbyownerQueryModel(AlipayModel):
    query_customer_by_bd_work_no_request: Optional[QueryCustomerByBdWorkNoRequest] = None
