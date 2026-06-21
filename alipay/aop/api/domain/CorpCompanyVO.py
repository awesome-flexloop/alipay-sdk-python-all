#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CorpManagerVO import CorpManagerVO
from alipay.aop.api.domain.CorpShareholderVO import CorpShareholderVO
from alipay.aop.api.domain.CurrencyVO import CurrencyVO
from alipay.aop.api.domain.OperaPersonVO import OperaPersonVO
from alipay.aop.api.domain.PersonSimpleVO import PersonSimpleVO
from alipay.aop.api.domain.RegisteredAddressVO import RegisteredAddressVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CorpCompanyVO(AlipayModel):
    business_activities: Optional[str] = None
    business_period: Optional[str] = None
    company_maintainer: Optional[List[OperaPersonVO]] = None
    company_name: Optional[str] = None
    company_name_en: Optional[str] = None
    company_status: Optional[str] = None
    company_type: Optional[str] = None
    contact_no: Optional[str] = None
    corp_manager_list: Optional[List[CorpManagerVO]] = None
    corp_shareholder_list: Optional[List[CorpShareholderVO]] = None
    country: Optional[str] = None
    currency: Optional[List[CurrencyVO]] = None
    email: Optional[str] = None
    filing_annual_return_start_date: Optional[str] = None
    finance_year_settlement: Optional[str] = None
    incorporation_area: Optional[str] = None
    incorporation_country: Optional[str] = None
    incorporation_date: Optional[str] = None
    legal_person: Optional[PersonSimpleVO] = None
    ou_code: Optional[str] = None
    parent_company: Optional[str] = None
    previous_name: Optional[str] = None
    registered_address_format: Optional[RegisteredAddressVO] = None
    registered_office_address_en: Optional[str] = None
    registration_no: Optional[str] = None
    shareholders_meeting_date: Optional[str] = None
