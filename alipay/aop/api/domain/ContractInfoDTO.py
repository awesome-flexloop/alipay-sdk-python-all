#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CollectionFileDTO import CollectionFileDTO
from alipay.aop.api.domain.InvoicingNoAndDate import InvoicingNoAndDate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractInfoDTO(AlipayModel):
    ar_id: Optional[str] = None
    contract_info_no: Optional[str] = None
    files: Optional[List[CollectionFileDTO]] = None
    invoicing_no_and_date: Optional[List[InvoicingNoAndDate]] = None
    other_files: Optional[List[CollectionFileDTO]] = None
