#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.QueryInvoiceInfoByOuOpenApiDTO import QueryInvoiceInfoByOuOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInvoiceInfoQueryModel(AlipayModel):
    query_invoice_info_by_ou_open_api_dto: Optional[QueryInvoiceInfoByOuOpenApiDTO] = None
